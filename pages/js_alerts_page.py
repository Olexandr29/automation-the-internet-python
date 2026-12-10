from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from pages.components.footer_component import FooterComponent

class JavaScriptAlertsPage(BasePage):
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

        self.locators = {
            "header" : (By.CSS_SELECTOR, "a.home-link"),
            "heading" : (By.XPATH, ""),
            "paragraph" : (By.XPATH, "")
        }

        self.footer = FooterComponent(driver, timeout)

    def get_footer(self):
        return self.footer

    def is_header_visible(self):
        return self.is_visible(self.locators["header"])

    def get_header_before_part(self):
        return self.get_pseudo_element_content(self.locators["header"], "::before")

    def get_header_after_part(self):
            return self.get_pseudo_element_content(self.locators["header"], "::after")
        
    def get_full_header(self):
            before = self.get_header_before_part()
            after = self.get_header_after_part()      
            return f"{before} {after}"

    def is_correct_header_displayed(self, expected_header):
            return (
                  self.is_visible(self.locators["header"]) 
                  and self.get_full_header() == expected_header
            )

    def is_header_link_correct(self, expected_header_link, expected_link_url):
          element = self.find(self.locators["header"])
          return (
                self.get_header_before_part() == expected_header_link
                and element.tag_name == "a"
                and element.get_attribute("href") == expected_link_url
          )

    def is_header_text_correct(self, expected_header_text):
          return self.get_header_after_part() == expected_header_text