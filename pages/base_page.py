from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure
from utils.reporter import Reporter
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains

DEFAULT_TIMEOUT_SECONDS = 10

class BasePage:
    def __init__(self, driver, timeout = DEFAULT_TIMEOUT_SECONDS):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_elements(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def find_element_by_number(self, locator, number):
        elements = self.find_elements(locator)
        return elements[number - 1]

    def get_amount_of_elements(self, locator):
        array = self.find_elements(locator)
        return len(array)

    def click(self, locator):
        element = self.find(locator)
        element.click()
        return element
    
    def type(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def is_visible(self, locator):
            return self.find(locator).is_displayed()
    
    def get_text(self, locator):
        element = self.find(locator)
        return element.text

    def get_text_content(self, locator):
        element = self.find(locator)
        return element.get_property("textContent")

    def get_attributte_value(self, locator):
            webelement = self.find(locator)
            return webelement.get_attribute("value")
       
    def get_key_name(self, key):
        for name, value in vars(Keys).items():
            if value == key:
                return name
        return key

    def press_key(self, locator, specific_key):
        key_name = self.get_key_name(specific_key)
        with Reporter.step(f'Press {key_name} key'):
            element = self.find(locator);
            element.send_keys(specific_key)

    def press_key_on_element(self, element, specific_key, title_for_Allure):
            key_name = self.get_key_name(specific_key)
            with Reporter.step(f'Press {key_name} key {title_for_Allure}'):
                element.send_keys(specific_key)        

    def focus_element(self, element, title_for_Allure):
        with Reporter.step(f'Focus webelement {title_for_Allure}'):
            actions = ActionChains(self.driver)   
            for _ in range(10):
                active_element = self.driver.switch_to.active_element
                if active_element == element:
                        return 
            
                actions.send_keys(Keys.TAB).perform()  

    def is_element_focused(self, element):
        return self.driver.switch_to.active_element == element   

    def wait_until_element_is_enabled(self, locator):
         return self.wait.until(
              lambda driver: driver.find_element(*locator).is_enabled())
    
    def wait_until_element_absent(self, locator):
            return WebDriverWait(self.driver, 10).until(EC.invisibility_of_element_located(locator))

    def is_element_absent_or_hidden(self, locator):
            elements = self.driver.find_elements(*locator)
            return len(elements) == 0 or not elements[0].is_displayed()

    def is_correct_element_displayed(self, locator, expectedResult):
            return self.is_visible(locator) and self.get_text(locator) == expectedResult;

    def get_document_ready_state(self):
            ready_state = self.driver.execute_script("return document.readyState")
            return ready_state

    def get_pseudo_element_content(self, locator, pseudo_element):
            element = self.find(locator)
            content = self.driver.execute_script(
                """
                return window.getComputedStyle(
                arguments[0], arguments[1]
                ).content;
                """,
                element,
                pseudo_element
            )

            return content.strip('"') if content else content

    