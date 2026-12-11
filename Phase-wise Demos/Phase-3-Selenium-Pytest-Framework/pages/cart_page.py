from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage


class CartPage(BasePage):
    _ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    _CHECKOUT = (By.ID, "checkout")
    _CONTINUE_SHOPPING = (By.ID, "continue-shopping")

    def item_names(self) -> list[str]:
        self.find(self._CHECKOUT)  # wait for the cart page (works for an empty cart too)
        return [e.text for e in self.driver.find_elements(*self._ITEM_NAMES)]

    def checkout(self) -> CheckoutPage:
        self.click(self._CHECKOUT)
        return CheckoutPage(self.driver)
