from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from pages.components.footer_component import FooterComponent
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from utils.reporter import Reporter

class JavaScriptAlertsPage(BasePage):
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

        self.locators = {
            "header" : (By.CSS_SELECTOR, "a.home-link"),
            "h3_heading" : (By.TAG_NAME, "h3"),
            "paragraph" : (By.XPATH, "//p[starts-with(text(), 'Here are')]"),
            "buttons" : (By.TAG_NAME, "button"),
            "alert_btn" : (By.XPATH, "//button[text()='Click for JS Alert']"),
            "confirm_btn" : (By.XPATH, "//button[text()='Click for JS Confirm']"),
            "prompt_btn" : (By.XPATH, "//button[text()='Click for JS Prompt']"),
            "h4_heading" : (By.TAG_NAME, "h4"),
            "result" : (By.ID, "result")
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

    def is_correct_h3_heading_displayed(self, expected_heading):
          return self.is_correct_element_displayed(self.locators["h3_heading"], expected_heading)

    def is_correcte_paragraph_displayed(self, expected_paragraph):
          return self.is_correct_element_displayed(self.locators["paragraph"], expected_paragraph)

    def get_buttons_amount(self):
          return self.get_amount_of_elements(self.locators["buttons"])

    def is_correct_alert_btn_displayed(self, expected_btn_title):
          return self.is_correct_element_displayed(self.locators["alert_btn"], expected_btn_title)

    def is_correct_confirm_btn_displayed(self, expected_btn_title):
          return self.is_correct_element_displayed(self.locators["confirm_btn"], expected_btn_title)

    def is_correct_prompt_btn_displayed(self, expected_btn_title):
          return self.is_correct_element_displayed(self.locators["prompt_btn"], expected_btn_title)

    def is_correct_h4_heading_displayed(self, expected_headig):
          return self.is_correct_element_displayed(self.locators["h4_heading"], expected_headig)

    def open_js_alert(self):
      with Reporter.step("Click on the Alert button"):
          return self.click(self.locators["alert_btn"])

    def wait_popup_opened(self):
         self.wait.until(EC.alert_is_present())

    def wait_popup_closed(self):
          self.wait.until(EC.alert_is_not_present())

    def get_result_message(self):
          return self.get_text_content(self.locators["result"])

    def open_js_confirm(self):
          with Reporter.step("Click on the Confirm button"):
                return self.click(self.locators["confirm_btn"])

    def open_js_prompt(self):
          with Reporter.step("Click on the Prompt button"):
              return self.click(self.locators["prompt_btn"])

    def press_escape_for_alert_popup(self, element):
          return self.press_key_on_element(element, Keys.ESCAPE)

    def focus_alert_btn(self):
          alert_btn_element = self.find(self.locators["alert_btn"])
          return self.focus_element(alert_btn_element, "Alert button")

    def is_alert_btn_focused(self):
            alert_btn_element = self.find(self.locators["alert_btn"])
            return self.is_element_focused(alert_btn_element)

    def press_enter_to_click_alert_btn(self):
            alert_btn_element = self.find(self.locators["alert_btn"])
            return self.press_key_on_element(alert_btn_element, Keys.ENTER, "on Alert button")

    def focus_confirm_btn(self):
          confirm_btn_element = self.find(self.locators["confirm_btn"])
          return self.focus_element(confirm_btn_element, "Confirm button")

    def is_confirm_btn_focused(self):
            confirm_btn_element = self.find(self.locators["confirm_btn"])
            return self.is_element_focused(confirm_btn_element)

    def press_space_to_click_confirm_btn(self):
            confirm_btn_element = self.find(self.locators["confirm_btn"])
            return self.press_key_on_element(confirm_btn_element, Keys.SPACE, "on Confirm button")

    def focus_prompt_btn(self):
          prompt_btn_element = self.find(self.locators["prompt_btn"])
          return self.focus_element(prompt_btn_element, "Prompt button")

    def is_prompt_btn_focused(self):
            prompt_btn_element = self.find(self.locators["prompt_btn"])
            return self.is_element_focused(prompt_btn_element)

    def press_enter_to_click_prompt_btn(self):
            prompt_btn_element = self.find(self.locators["prompt_btn"])
            return self.press_key_on_element(prompt_btn_element, Keys.ENTER, "on Prompt button")



          


          