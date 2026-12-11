"""Common, waiting actions for every page (Days 18 and 20). Pages never call time.sleep."""
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.config_reader import get_config
from utils.logger import get_logger


class BasePage:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.config = get_config()
        self.wait = WebDriverWait(driver, self.config["timeout"])
        self.log = get_logger(self.__class__.__name__)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        self.wait.until(EC.presence_of_all_elements_located(locator))
        return self.driver.find_elements(*locator)

    def click(self, locator):
        self.log.info("click %s", locator)
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text: str):
        self.log.info("type into %s", locator)
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def text_of(self, locator) -> str:
        return self.find(locator).text

    def is_present(self, locator) -> bool:
        return len(self.driver.find_elements(*locator)) > 0
