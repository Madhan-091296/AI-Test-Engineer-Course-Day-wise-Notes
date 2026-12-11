"""Cart tests: badge count, cart contents, remove."""
import pytest


@pytest.mark.smoke
def test_add_one_item_updates_badge(inventory):
    inventory.add_to_cart("Sauce Labs Backpack")
    assert inventory.cart_count() == 1


@pytest.mark.regression
def test_cart_lists_added_items_in_order(inventory):
    cart = inventory.add_to_cart("Sauce Labs Backpack").add_to_cart("Sauce Labs Bike Light").open_cart()
    assert cart.item_names() == ["Sauce Labs Backpack", "Sauce Labs Bike Light"]


@pytest.mark.regression
def test_remove_item_clears_badge(inventory):
    inventory.add_to_cart("Sauce Labs Backpack").remove_from_cart("Sauce Labs Backpack")
    assert inventory.cart_count() == 0
