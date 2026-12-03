from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from utils.reporter import Reporter

class FooterComponent(BasePage):
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

        self.locators = {
            "footer" : (By.XPATH, "//div[@style='text-align: center;']"),
            "footer_link_selenium" : (By.LINK_TEXT, "Elemental Selenium"),
            "footer_link_sauce_labs" : (By.LINK_TEXT, "Sauce Labs")
        }

    def is_footer_displayed(self):
        with Reporter.step("Observe the Footer visibillity"):
            return self.is_visible(self.locators["footer"])
    
    def get_footer_text(self):
        return self.get_text(self.locators["footer"])

    def is_footer_link_selenium_displayed(self):
        with Reporter.step("Observe the Footer Links visibillity"):
            return self.is_visible(self.locators["footer_link_selenium"])

    def get_footer_link_selenium_text(self):
        return self.get_text(self.locators["footer_link_selenium"])

    def is_footer_link_sauce_labs_displayed(self):
        return self.is_visible(self.locators["footer_link_sauce_labs"])
    
    def get_footer_link_sauce_labs_text(self):
        return self.get_text(self.locators["footer_link_sauce_labs"])    


