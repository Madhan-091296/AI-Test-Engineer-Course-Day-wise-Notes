"""Product list and sorting (Python list skills from Day 15 used in the assertions)."""
import pytest


@pytest.mark.smoke
def test_six_products_are_listed(inventory):
    assert len(inventory.product_names()) == 6


@pytest.mark.regression
@pytest.mark.parametrize("option, key, reverse", [
    ("Name (A to Z)", "name", False),
    ("Name (Z to A)", "name", True),
    ("Price (low to high)", "price", False),
    ("Price (high to low)", "price", True),
])
def test_sorting(inventory, option, key, reverse):
    inventory.sort_by(option)
    values = inventory.product_names() if key == "name" else inventory.product_prices()
    assert values == sorted(values, reverse=reverse), f"{option}: got {values}"
