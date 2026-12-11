from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.inventory_page import InventoryPage


class LoginPage(BasePage):
    _USERNAME = (By.ID, "user-name")
    _PASSWORD = (By.ID, "password")
    _LOGIN_BUTTON = (By.ID, "login-button")
    _ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def open(self) -> "LoginPage":
        self.driver.get(self.config["base_url"])
        return self

    def login(self, username: str, password: str) -> InventoryPage:
        self.type(self._USERNAME, username)
        self.type(self._PASSWORD, password)
        self.click(self._LOGIN_BUTTON)
        return InventoryPage(self.driver)

    def error_message(self) -> str:
        return self.text_of(self._ERROR)

    def is_displayed(self) -> bool:
        return self.is_present(self._LOGIN_BUTTON)
