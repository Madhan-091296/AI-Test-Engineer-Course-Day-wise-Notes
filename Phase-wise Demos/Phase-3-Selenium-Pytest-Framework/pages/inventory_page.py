from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    _TITLE = (By.CLASS_NAME, "title")
    _ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    _ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    _SORT = (By.CLASS_NAME, "product_sort_container")
    _CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    _CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    _MENU = (By.ID, "react-burger-menu-btn")
    _LOGOUT = (By.ID, "logout_sidebar_link")

    @staticmethod
    def _button_id(action: str, product: str) -> str:
        # Sauce Demo ids follow the product name: add-to-cart-sauce-labs-backpack
        return f"{action}-" + product.lower().replace(" ", "-")

    def title(self) -> str:
        return self.text_of(self._TITLE)

    def add_to_cart(self, product: str) -> "InventoryPage":
        self.click((By.ID, self._button_id("add-to-cart", product)))
        return self

    def remove_from_cart(self, product: str) -> "InventoryPage":
        self.click((By.ID, self._button_id("remove", product)))
        return self

    def cart_count(self) -> int:
        return int(self.driver.find_element(*self._CART_BADGE).text) if self.is_present(self._CART_BADGE) else 0

    def sort_by(self, visible_text: str) -> "InventoryPage":
        Select(self.find(self._SORT)).select_by_visible_text(visible_text)
        return self

    def product_names(self) -> list[str]:
        return [e.text for e in self.find_all(self._ITEM_NAMES)]

    def product_prices(self) -> list[float]:
        return [float(e.text.replace("$", "")) for e in self.find_all(self._ITEM_PRICES)]

    def open_cart(self):
        from pages.cart_page import CartPage  # imported here to avoid a circular import
        self.click(self._CART_LINK)
        return CartPage(self.driver)

    def logout(self):
        from pages.login_page import LoginPage
        self.click(self._MENU)
        self.click(self._LOGOUT)
        return LoginPage(self.driver)
