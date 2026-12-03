from test_data.footer_data import FooterData
from pages.components.footer_component import FooterComponent

class FooterAssertions:

    def generalFooterAssertions(self, footer: FooterComponent):
        assert footer.is_footer_displayed() is True, "The footer is not displayed"
                # assert self.broken_images_page.is_footer_displayed() is True, "The footer is not displayed"

        assert footer.get_footer_text() == FooterData.FOOTER, f"The footer text is not '{FooterData.FOOTER}' "
        # but equal {self.broken_images_page.get_footer_text()}"
        assert footer.is_footer_link_selenium_displayed() is True, "The footer link is not displayed"
        assert footer.get_footer_link_selenium_text() == FooterData.FOOTER_LINK_SELENIUM, f"The link text is not '{FooterData.FOOTER_LINK_SELENIUM}'"
        # but equal {self.broken_images_page.get_footer_link_selenium_text()}"
        assert footer.is_footer_link_sauce_labs_displayed() is True, "The footer link is not displayed"
        assert footer.get_footer_link_sauce_labs_text() == FooterData.FOOTER_LINK_SAUCE_LABS, f"The link text is not '{FooterData.FOOTER_LINK_SAUCE_LABS}' "
        # but equal {self.broken_images_page.get_footer_link_sauce_labs_text()}"
        
        