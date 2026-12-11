from tests.base_test import BaseTest, pytest
from pages.js_alerts_page import JavaScriptAlertsPage
from pages.components.footer_component import FooterComponent
from tests.assertions.footer_assertions import FooterAssertions
from test_data.js_alerts_data import JSAlertsData

class TestJavaScriptAlerts(BaseTest):

    @pytest.fixture(autouse=True)
    def setup_java_script_alerts(self, setup_test):
        self.js_alerts_page = self.home_page.open_js_alerts_page()
        self.footer_assertion = FooterAssertions()

    def test_TC47_Verify_initial_JS_Alerts_page_content(self):
        assert self.driver.current_url == f"{self.base_url}{JSAlertsData.URL}", "the URL is wrong"
        assert self.js_alerts_page.get_document_ready_state() == "complete", "The state of the page is not complete"
        assert self.js_alerts_page.is_correct_header_displayed(JSAlertsData.HEADER) == True, "The page header is not displayed correctly"
        assert self.js_alerts_page.is_header_link_correct(JSAlertsData.HEADER_BEFOR_PART, f"{self.base_url}/") == True, "The header link is not correct"
        assert self.js_alerts_page.is_header_text_correct(JSAlertsData.HEADER_AFTER_PART) == True, "The header text is not correct"
        assert self.js_alerts_page.is_correct_h3_heading_displayed(JSAlertsData.H3_HEADING) == True, "The h3 heading is not correct or not displayed"
        assert self.js_alerts_page.is_correcte_paragraph_displayed(JSAlertsData.PARAGRAPH) == True, "The paragraph is not correct or not displayed"
        assert self.js_alerts_page.get_buttons_amount() == JSAlertsData.BUTTONS_AMOUNT, "The buttons amount is wrong"
        assert self.js_alerts_page.is_correct_alert_btn_displayed(JSAlertsData.ALERT_BTN_TITLE) == True, "The alert button is not correct or not displayed"
        assert self.js_alerts_page.is_correct_confirm_btn_displayed(JSAlertsData.CONFIRM_BTN_TITLE) == True, "The confirm button is not correct or not displayed"
        assert self.js_alerts_page.is_correct_prompt_btn_displayed(JSAlertsData.PROMPT_BTN_TITLE) == True, "The prompt button is not correct or not displayed"
        assert self.js_alerts_page.is_correct_h4_heading_displayed(JSAlertsData.H4_HEADING) == True, "The h4 heading is not correct or not displayed"
        self.footer_assertion.generalFooterAssertions(self.js_alerts_page.get_footer())
