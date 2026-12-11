from selenium.webdriver.common.by import By

from pages.base_page import BasePage


def money(label: str) -> float:
    """'Item total: $39.98' -> 39.98"""
    return float(label.split("$")[1])


class CheckoutPage(BasePage):
    _FIRST_NAME = (By.ID, "first-name")
    _LAST_NAME = (By.ID, "last-name")
    _POSTAL_CODE = (By.ID, "postal-code")
    _CONTINUE = (By.ID, "continue")
    _CANCEL = (By.ID, "cancel")
    _ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    _ITEM_TOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    _TAX = (By.CLASS_NAME, "summary_tax_label")
    _TOTAL = (By.CLASS_NAME, "summary_total_label")
    _FINISH = (By.ID, "finish")
    _COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def fill_details(self, first: str, last: str, postal: str) -> "CheckoutPage":
        self.type(self._FIRST_NAME, first)
        self.type(self._LAST_NAME, last)
        self.type(self._POSTAL_CODE, postal)
        self.click(self._CONTINUE)
        return self

    def error_message(self) -> str:
        return self.text_of(self._ERROR)

    def totals(self) -> dict:
        return {
            "item_total": money(self.text_of(self._ITEM_TOTAL)),
            "tax": money(self.text_of(self._TAX)),
            "total": money(self.text_of(self._TOTAL)),
        }

    def cancel(self):
        self.click(self._CANCEL)

    def finish(self) -> "CheckoutPage":
        self.click(self._FINISH)
        return self

    def confirmation(self) -> str:
        return self.text_of(self._COMPLETE_HEADER)
