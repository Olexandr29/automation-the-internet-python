from test_data.footer_data import FooterData
from pages.components.footer_component import FooterComponent

class FooterAssertions:

    def generalFooterAssertions(self, footer: FooterComponent):
        assert footer.is_footer_displayed(FooterData.FOOTER) is True, "The footer is not displayed"
        assert footer.is_footer_link_selenium_displayed(FooterData.FOOTER_LINK_SELENIUM) is True, f"The footer link is not '{FooterData.FOOTER_LINK_SELENIUM}'"
        assert footer.is_footer_link_sauce_labs_displayed(FooterData.FOOTER_LINK_SAUCE_LABS) is True, f"The footer link is not '{FooterData.FOOTER_LINK_SAUCE_LABS}' "
        
        