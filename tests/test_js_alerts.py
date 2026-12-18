from tests.base_test import BaseTest, pytest
from pages.js_alerts_page import JavaScriptAlertsPage
from pages.components.footer_component import FooterComponent
from tests.assertions.footer_assertions import FooterAssertions
from test_data.js_alerts_data import JSAlertsData
from selenium.webdriver.common.keys import Keys
import allure
from utils.reporter import Reporter

@allure.feature("JavaScript Alerts")
@pytest.mark.regression
class TestJavaScriptAlerts(BaseTest):

    @pytest.fixture(autouse=True)
    def setup_java_script_alerts(self, setup_test):
        self.js_alerts_page = self.home_page.open_js_alerts_page()
        self.footer_assertion = FooterAssertions()

    @pytest.mark.smoke
    def test_TC47_Verify_initial_JS_Alerts_page_content(self):
        with Reporter.step("Open JS Alerts page"):
            assert self.driver.current_url == f"{self.base_url}{JSAlertsData.URL}", "the URL is wrong"
            assert self.js_alerts_page.get_document_ready_state() == "complete", "The state of the page is not complete"
        with Reporter.step("Observe the Page Header visibillity"):
            assert self.js_alerts_page.is_correct_header_displayed(JSAlertsData.HEADER) == True, "The page header is not displayed correctly"
        with Reporter.step("Observe the Page Header consists of the link and the text"):
            assert self.js_alerts_page.is_header_link_correct(JSAlertsData.HEADER_BEFOR_PART, f"{self.base_url}/") == True, "The header link is not correct"
            assert self.js_alerts_page.is_header_text_correct(JSAlertsData.HEADER_AFTER_PART) == True, "The header text is not correct"        
        with Reporter.step("Observe the H3 Heading visibillity"):
            assert self.js_alerts_page.is_correct_h3_heading_displayed(JSAlertsData.H3_HEADING) == True, "The h3 heading is not correct or not displayed"
        with Reporter.step("Observe the Text Description visibillity"):
            assert self.js_alerts_page.is_correcte_paragraph_displayed(JSAlertsData.PARAGRAPH) == True, "The paragraph is not correct or not displayed"
        with Reporter.step("Observe the Buttons Alert, Confirm and Prompt are visible"):
            assert self.js_alerts_page.get_buttons_amount() == JSAlertsData.BUTTONS_AMOUNT, "The buttons amount is wrong"
            assert self.js_alerts_page.is_correct_alert_btn_displayed(JSAlertsData.ALERT_BTN_TITLE) == True, "The alert button is not correct or not displayed"
            assert self.js_alerts_page.is_correct_confirm_btn_displayed(JSAlertsData.CONFIRM_BTN_TITLE) == True, "The confirm button is not correct or not displayed"
            assert self.js_alerts_page.is_correct_prompt_btn_displayed(JSAlertsData.PROMPT_BTN_TITLE) == True, "The prompt button is not correct or not displayed"
        with Reporter.step("Observe the H4 Heading visibillity"):
            assert self.js_alerts_page.is_correct_h4_heading_displayed(JSAlertsData.H4_HEADING) == True, "The h4 heading is not correct or not displayed"
        self.footer_assertion.generalFooterAssertions(self.js_alerts_page.get_footer())

    @pytest.mark.smoke
    def test_TC48_Verify_JS_Alert(self):
        self.js_alerts_page.open_js_alert()
        self.js_alerts_page.wait_popup_opened()
        alert = self.driver.switch_to.alert
        assert alert.text == JSAlertsData.ALERT_POPUP_TXT, "The alert pop-up text is wrong"
        with Reporter.step("Click on Ok button"):
            alert.accept()
        assert self.js_alerts_page.get_result_message() == JSAlertsData.ALERT_RESULT_MSG, "The alert result text is wrong"

    @pytest.mark.smoke
    def test_TC49_Verify_JS_Confirm(self):
        self.js_alerts_page.open_js_confirm()
        self.js_alerts_page.wait_popup_opened()
        confirm = self.driver.switch_to.alert
        assert confirm.text == JSAlertsData.CONFIRM_POPUP_TXT, "The confirm pop-up text is wrong"
        with Reporter.step("Click on Ok button"):
            confirm.accept()
        assert self.js_alerts_page.get_result_message() == JSAlertsData.CONFIRM_OK_RESULT_MSG, "The confirm positive result text is wrong"
        self.js_alerts_page.open_js_confirm()
        self.js_alerts_page.wait_popup_opened()
        assert confirm.text == JSAlertsData.CONFIRM_POPUP_TXT, "The confirm pop-up text is wrong"
        with Reporter.step("Click on Cancel button"):
            confirm.dismiss()
        assert self.js_alerts_page.get_result_message() == JSAlertsData.CONFIRM_CENCEL_RESULT_MSG, "The confirm negative result text is wrong"

    @pytest.mark.smoke
    def test_TC50_Verify_JS_Prompt(self):
        self.js_alerts_page.open_js_prompt()
        self.js_alerts_page.wait_popup_opened()
        prompt = self.driver.switch_to.alert
        assert prompt.text == JSAlertsData.PROMPT_POPUP_TXT, "The prompt pop-up text is wrong"
        with Reporter.step(f"Enter the value '{JSAlertsData.INPUT_TEXT_MIXED_CASE}' to the input field"):
            prompt.send_keys(JSAlertsData.INPUT_TEXT_MIXED_CASE)
        with Reporter.step("Click on Ok button"):
            prompt.accept()
        assert self.js_alerts_page.get_result_message() == f"{JSAlertsData.START_PART_OF_PROMPT_RESULT_MSG} {JSAlertsData.INPUT_TEXT_MIXED_CASE}", "The prompt result text is wrong"

        self.js_alerts_page.open_js_prompt()
        self.js_alerts_page.wait_popup_opened()
        prompt = self.driver.switch_to.alert
        assert prompt.text == JSAlertsData.PROMPT_POPUP_TXT, "The prompt pop-up text is wrong"
        with Reporter.step("Click on Cancel button"):
            prompt.dismiss()
        assert self.js_alerts_page.get_result_message() == JSAlertsData.PROMPT_CENCEL_RESULT_MSG, "The prompt result text is wrong"


    def test_TC51_Verify_initial_page_content_after_refresh(self):
        self.js_alerts_page.open_js_alert()
        self.js_alerts_page.wait_popup_opened()
        alert = self.driver.switch_to.alert
        assert alert.text == JSAlertsData.ALERT_POPUP_TXT, f"The alert pop-up text is wrong and now it's = {alert.text}"
        with Reporter.step("Click on Cancel button"):
            alert.dismiss()
        assert self.js_alerts_page.get_result_message() == JSAlertsData.ALERT_RESULT_MSG, "The alert result text is wrong"
        with Reporter.step("Click the browser Refresh button"):
            self.driver.refresh()
        assert self.js_alerts_page.get_result_message() == JSAlertsData.INITIAL_EMPTY_RESULT_MSG,  "The alert reuslt text should dissapear, and be empty"
        self.js_alerts_page.open_js_confirm()
        self.js_alerts_page.wait_popup_opened()
        confirm = self.driver.switch_to.alert
        assert confirm.text == JSAlertsData.CONFIRM_POPUP_TXT, f"The prompt pop-up text is wrong and now it's = {confirm.text}"
        with Reporter.step("Click on Ok button"):
            confirm.accept()
        assert self.js_alerts_page.get_result_message() == JSAlertsData.CONFIRM_OK_RESULT_MSG, "The confirm result text is wrong"
        with Reporter.step("Click the browser Refresh button"):
            self.driver.refresh()
        assert self.js_alerts_page.get_result_message() == JSAlertsData.INITIAL_EMPTY_RESULT_MSG,  "The alert reuslt text should dissapear, and be empty"
        self.js_alerts_page.open_js_prompt()
        self.js_alerts_page.wait_popup_opened()
        prompt = self.driver.switch_to.alert
        assert prompt.text == JSAlertsData.PROMPT_POPUP_TXT, "The prompt pop-up text is wrong"
        with Reporter.step(f"Enter the value '{JSAlertsData.INPUT_TEXT_ALPHANUMERIC_SPECIAL_CHARS}' to the input field"):
            prompt.send_keys(JSAlertsData.INPUT_TEXT_ALPHANUMERIC_SPECIAL_CHARS)
        with Reporter.step("Click on Ok button"):
            prompt.accept()
        expected_result = f"{JSAlertsData.START_PART_OF_PROMPT_RESULT_MSG} {JSAlertsData.INPUT_TEXT_ALPHANUMERIC_SPECIAL_CHARS}"
        assert self.js_alerts_page.get_result_message() == expected_result, f"Incorrect result for input: {JSAlertsData.INPUT_TEXT_ALPHANUMERIC_SPECIAL_CHARS}"
        with Reporter.step("Click the browser Refresh button"):
            self.driver.refresh()
        assert self.js_alerts_page.get_result_message() == JSAlertsData.INITIAL_EMPTY_RESULT_MSG,  "The alert reuslt text should dissapear, and be empty"
        
    def test_TC52_Verify_the_possibillity_using_keyboard(self):
        self.js_alerts_page.focus_alert_btn()
        assert self.js_alerts_page.is_alert_btn_focused() == True, "The alert button should be focused"
        self.js_alerts_page.press_enter_to_click_alert_btn()
        self.js_alerts_page.wait_popup_opened()
        alert = self.driver.switch_to.alert
        assert alert.text == JSAlertsData.ALERT_POPUP_TXT, "The alert text is wrong"
        alert.accept()
        assert self.js_alerts_page.get_result_message() == JSAlertsData.ALERT_RESULT_MSG, "The alert result message is wrong"
        self.js_alerts_page.focus_confirm_btn()
        assert self.js_alerts_page.is_confirm_btn_focused() == True, "The Confirm button should be focused"
        self.js_alerts_page.press_space_to_click_confirm_btn()
        self.js_alerts_page.wait_popup_opened()
        confirm = self.driver.switch_to.alert
        assert confirm.text == JSAlertsData.CONFIRM_POPUP_TXT, "The Confirm text is wrong"
        confirm.accept()
        assert self.js_alerts_page.get_result_message() == JSAlertsData.CONFIRM_OK_RESULT_MSG, "The confirm result message is wrong"
        self.js_alerts_page.focus_prompt_btn()
        assert self.js_alerts_page.is_prompt_btn_focused() == True, "The Confirm button should be focused"
        self.js_alerts_page.press_enter_to_click_prompt_btn()
        self.js_alerts_page.wait_popup_opened()
        prompt = self.driver.switch_to.alert
        assert prompt.text == JSAlertsData.PROMPT_POPUP_TXT, "The Prompt text is wrong"
        prompt.dismiss()
        assert self.js_alerts_page.get_result_message() == JSAlertsData.PROMPT_CENCEL_RESULT_MSG, "The Prompt result message is wrong"


    # @allure.title("{param_id}")
    # @pytest.mark.smoke
    # @pytest.mark.parametrize(
    #     "input_value", 
    #     JSAlertsData.PROMPT_INPUT_VALUES
    # )
    # def test_53_64_Verify_JS_Prompt_input_field_(self, input_value):
    #     self.js_alerts_page.open_js_prompt()
    #     self.js_alerts_page.wait_popup_opened()
    #     prompt = self.driver.switch_to.alert
    #     assert prompt.text == JSAlertsData.PROMPT_POPUP_TXT, "The prompt pop-up text is wrong"
    #     with Reporter.step(f"Enter the value '{input_value}' to the input field"):
    #         prompt.send_keys(input_value)
    #     with Reporter.step("Click on Ok button"):
    #         prompt.accept()
    #     expected_result = f"{JSAlertsData.START_PART_OF_PROMPT_RESULT_MSG} {input_value}"
    #     assert self.js_alerts_page.get_result_message() == expected_result, f"Incorrect result for input: {repr(input_value)}"




