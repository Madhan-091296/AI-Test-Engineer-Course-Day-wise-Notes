"""Appium example (Day 28). Shown as a walkthrough: it needs an Appium server, an Android emulator
and an app, which are set up by the instructor or a device cloud (BrowserStack, Sauce Labs, LambdaTest).

Setup outline:
  npm install -g appium
  appium driver install uiautomator2
  appium                                   # starts the server on http://127.0.0.1:4723
  pip install Appium-Python-Client
Use the Sauce Labs sample app ("My Demo App") or any app you are allowed to test.
"""
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy

options = UiAutomator2Options()
options.platform_name = "Android"
options.device_name = "emulator-5554"           # adb devices shows the name
options.app = "/path/to/your-app.apk"           # or app_package + app_activity for an installed app

driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
try:
    # Accessibility ids are the mobile version of data-test attributes: the most stable locator.
    # The ids below are examples: read the real ones for your app with Appium Inspector.
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "open menu").click()
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "menu item log in").click()
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Username input field").send_keys("bob@example.com")
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Password input field").send_keys("10203040")
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Login button").click()
finally:
    driver.quit()
