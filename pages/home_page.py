from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.locators = {
            "login_link" : (By.LINK_TEXT, "Form Authentication"),
            "dropdown_link" : (By.LINK_TEXT, "Dropdown"),
            "checkbox_link" : (By.LINK_TEXT, "Checkboxes"),
            "brocken_images_link" : (By.LINK_TEXT, "Broken Images"),
            "dynamic_controls_link" : (By.LINK_TEXT, "Dynamic Controls"),
            "js_alerts_link" : (By.LINK_TEXT, "JavaScript Alerts")
        }
        
    def open_login_page(self):
        from pages.login_page import LoginPage
        self.click(self.locators["login_link"])
        return LoginPage(self.driver)

    def open_dropdown_page(self):
        from pages.dropdown_page import DropdownPage
        self.click(self.locators["dropdown_link"])
        return DropdownPage(self.driver)

    def is_dropdown_link_visible(self):
        return self.is_visible(self.locators["dropdown_link"])

    def open_checkbox_page(self):
        from pages.checkbox_page import CheckboxPage
        self.click(self.locators["checkbox_link"])
        return CheckboxPage(self.driver)

    def open_broken_images_page(self):
        from pages.broken_images_page import BrokenImagesPage
        self.click(self.locators["brocken_images_link"])
        return BrokenImagesPage(self.driver)

    def open_dynamic_controls_page(self):
        from pages.dynamic_controls_page import DynamicControlsPage
        self.click(self.locators["dynamic_controls_link"])
        return DynamicControlsPage(self.driver)

    def open_js_alerts_page(self):
        from pages.js_alerts_page import JavaScriptAlertsPage
        self.click(self.locators["js_alerts_link"])
        return JavaScriptAlertsPage(self.driver)