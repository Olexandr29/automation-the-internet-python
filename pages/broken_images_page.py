from pages.base_page import BasePage
from pages.components.footer_component import FooterComponent
from selenium.webdriver.common.by import By
from utils.reporter import Reporter

class BrokenImagesPage(BasePage):
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

        self.locators = {
            "header" : (By.TAG_NAME, "h3"),
            "imgs" : (By.XPATH, "//div[@class='example']//img")
        }

        self.footer = FooterComponent(driver, timeout)

    def get_footer(self):
        return self.footer
    
    def get_document_ready_state(self):
        ready_state = self.driver.execute_script("return document.readyState")
        return ready_state 

    def is_header_displayed(self):
            with Reporter.step("Observe the Header visibillity"):
                return self.is_visible(self.locators["header"])

    def get_header_text(self):
        return self.get_text(self.locators["header"])

    def get_imgs_amount(self):
        img_elements = self.find_elements(self.locators["imgs"])
        return len(img_elements)

    def is_img_loaded(self, img_number):
        with Reporter.step(f"Observe the image {img_number} is displayed correctly"):
            target_img = self.find_element_by_number(self.locators["imgs"], img_number)
            return self.driver.execute_script(
            "return arguments[0].complete && arguments[0].naturalWidth > 0;", target_img)
    
    
